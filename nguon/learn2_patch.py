# v92: "Sổ tay kiến thức": từng bài (kiến thức, hình, các dạng + ví dụ + lời giải), công thức MathJax,
# giáo viên thêm / sửa / ẩn bài cho học sinh (collection ktx), thanh công thức kiểu MathType.
# chạy sau learn_patch.py
import sys, re
P = "math-quiz.html"; s = open(P, encoding="utf-8").read()
if 'id="ktxModal"' in s: sys.exit("learn2: already applied")
def rep(old, new, cnt=1):
    global s
    n = s.count(old)
    if n != cnt: sys.exit("learn2: expected %d got %d: %s" % (cnt, n, old[:90]))
    s = s.replace(old, new)

rep('aria-checked="false">📘 Kiến thức theo chương</button>', 'aria-checked="false">📘 Sổ tay kiến thức</button>')
rep('và tra cứu kiến thức trọng tâm theo từng chương.', 'và tra cứu sổ tay kiến thức: từng bài, các dạng bài tập kèm ví dụ có lời giải.')
rep('để xem kiến thức theo chương.', 'để xem sổ tay kiến thức.')
rep('<button type="button" class="btn small" id="ktOpenAll">Mở tất cả</button></div>',
    '<button type="button" class="btn small" id="ktOpenAll">Mở tất cả</button><button type="button" class="btn small primary" id="ktNew" hidden>✏️ Soạn bài mới</button></div>\n        <p class="hint" id="ktTeachHint" hidden style="margin:0 0 10px">Thầy cô có thể sửa, ẩn hoặc thêm bài mới; học sinh của trường sẽ thấy ngay nội dung đã cập nhật.</p>')

MODAL = r'''<div class="modal" id="ktxModal" hidden>
  <div class="modal-card ktx-card" role="dialog" aria-modal="true" aria-labelledby="ktxTitle">
    <div class="row"><h2 id="ktxTitle" style="margin:0">Soạn bài trong sổ tay</h2><span class="spacer"></span><button class="btn small" id="ktxClose" type="button">Đóng</button></div>
    <p class="hint" id="ktxHint" style="margin:6px 0 0"></p>
    <div class="ktx-grid">
      <div class="ktx-form">
        <div class="row ktx-where"><div class="field"><label class="label" for="ktxG">Lớp</label><select id="ktxG"></select></div><div class="field" style="flex:1;min-width:0"><label class="label" for="ktxCh">Chương</label><select id="ktxCh" style="width:100%"></select></div></div>
        <div class="field" id="ktxChNewWrap" hidden><label class="label" for="ktxChNew">Tên chương mới</label><input id="ktxChNew" type="text" maxlength="120" placeholder="Ví dụ: Chuyên đề ôn thi vào lớp 10"></div>
        <div class="field"><label class="label" for="ktxT">Tên bài / đơn vị kiến thức</label><input id="ktxT" type="text" maxlength="160"></div>
        <div class="label">Thanh công thức (bấm để chèn vào ô đang soạn, như MathType)</div>
        <div class="mathbar ktx-bar" id="ktxBar"></div>
        <p class="hint" style="margin:4px 0 8px">Công thức đặt giữa hai dấu <code>$</code>, ví dụ <code>$\dfrac{a}{b}$</code>. Viết <code>**chữ đậm**</code> để nhấn mạnh. Xem trước ở khung bên cạnh.</p>
        <div class="field"><label class="label" for="ktxK">📌 Kiến thức cần nhớ <span class="hint">(mỗi dòng là một ý)</span></label><textarea id="ktxK" rows="7"></textarea></div>
        <div class="field"><div class="label">🖼 Hình minh hoạ</div>
          <div class="row" style="flex-wrap:wrap;gap:8px"><label class="btn small" for="ktxImg">Chọn ảnh…</label><input id="ktxImg" type="file" accept="image/*" hidden><button class="btn small" id="ktxImgDel" type="button" hidden>Bỏ ảnh</button><label id="ktxKeepWrap" class="ktx-chk"><input type="checkbox" id="ktxKeep" checked> Giữ hình vẽ có sẵn</label></div>
        </div>
        <div class="label" style="margin-top:8px">✍️ Các dạng bài tập</div>
        <div id="ktxDs"></div>
        <button class="btn small" id="ktxAddD" type="button">＋ Thêm dạng</button>
        <label class="ktx-chk" style="display:block;margin-top:10px"><input type="checkbox" id="ktxHide"> Tạm ẩn bài này với học sinh</label>
      </div>
      <div class="ktx-prev"><div class="label">Xem trước (học sinh sẽ thấy)</div><div id="ktxPrev" class="kt-ub"></div></div>
    </div>
    <div class="row" style="margin-top:14px;flex-wrap:wrap;gap:8px"><span class="stat" id="ktxMsg" style="color:var(--bad)"></span><span class="spacer"></span><button class="btn" id="ktxCancel" type="button">Huỷ</button><button class="btn primary" id="ktxSave" type="button">💾 Lưu cho học sinh</button></div>
  </div>
</div>
'''
rep('<div class="modal" id="pinModal" hidden>', MODAL + '<div class="modal" id="pinModal" hidden>')

CSS = r'''
details.kt-ch > .kt-body { display: block; }
details.kt-ch > summary .kt-badge { margin-left: auto; }
.kt-badge { font: 700 11px var(--f-body); padding: 2px 8px; border-radius: 999px; background: var(--paper); border: 1px solid var(--line); color: var(--muted); white-space: nowrap; }
.kt-badge.new { background: var(--accent); border-color: var(--accent); color: var(--on-accent); }
.kt-badge.upd { color: var(--accent-deep); border-color: var(--accent); } :root[data-gq="dark"] .kt-badge.upd { color: var(--accent); }
.kt-badge.hid { color: var(--bad); border-color: var(--bad); }
details.kt-sum, details.kt-unit { border: 1.5px solid var(--line); border-radius: 12px; margin: 8px 0; background: var(--paper); }
details.kt-sum > summary, details.kt-unit > summary { cursor: pointer; padding: 10px 12px; font: 700 15px var(--f-body); list-style: none; display: flex; gap: 8px; align-items: baseline; flex-wrap: wrap; }
details.kt-sum > summary::-webkit-details-marker, details.kt-unit > summary::-webkit-details-marker { display: none; }
details.kt-sum > summary::before, details.kt-unit > summary::before { content: "▸"; color: var(--accent); display: inline-block; transition: transform .15s; }
details.kt-sum[open] > summary::before, details.kt-unit[open] > summary::before { transform: rotate(90deg); }
details.kt-unit.hid { opacity: .7; border-style: dashed; }
.kt-un { color: var(--accent-deep); font-weight: 800; white-space: nowrap; } :root[data-gq="dark"] .kt-un { color: var(--accent); }
.kt-ut { flex: 1 1 200px; min-width: 0; }
.kt-sumb, .kt-ub { padding: 2px 14px 14px; }
.kt-ub h4 { margin: 12px 0 6px; font: 800 15px var(--f-display); }
.kt-ub ul { margin: 0; padding-left: 22px; } .kt-ub li { line-height: 1.65; margin: 2px 0; } .kt-ub li b { color: var(--accent-deep); } :root[data-gq="dark"] .kt-ub li b { color: var(--accent); }
.kt-ub .kt-figbox { margin: 10px 0 0; overflow-x: auto; }
.kt-fig-img { display: block; max-width: 100%; max-height: 380px; margin: 0 auto; border-radius: 10px; background: #fff; }
.kt-dang { border-left: 4px solid var(--accent); background: var(--card); border-radius: 0 12px 12px 0; padding: 10px 12px; margin: 10px 0; }
.kt-dt { font: 800 15px var(--f-display); color: var(--accent-deep); } :root[data-gq="dark"] .kt-dt { color: var(--accent); }
.kt-pp { margin: 4px 0 6px; line-height: 1.6; }
.kt-ex { margin: 8px 0 0; padding-top: 8px; border-top: 1px dashed var(--line); line-height: 1.6; }
details.kt-sol > summary { cursor: pointer; color: var(--accent-deep); font-weight: 700; font-size: 14px; margin-top: 4px; width: max-content; } :root[data-gq="dark"] details.kt-sol > summary { color: var(--accent); }
details.kt-sol > div { padding: 8px 10px; background: var(--paper); border-radius: 8px; margin-top: 6px; line-height: 1.65; }
.kt-ub mjx-container[display="true"], .kt-ub .MathJax { max-width: 100%; overflow-x: auto; overflow-y: hidden; }
ol.kt-steps { list-style: none; margin: 0; padding: 0; }
ol.kt-steps > li { margin: 0 0 6px; line-height: 1.7; }
.kt-bn { color: var(--accent-deep); white-space: nowrap; } :root[data-gq="dark"] .kt-bn { color: var(--accent); }
ol.kt-steps > li.kt-sh { font-weight: 800; margin-top: 10px; padding-top: 6px; border-top: 1px dashed var(--line); } ol.kt-steps > li.kt-sh:first-child { margin-top: 0; padding-top: 0; border-top: 0; }
ol.kt-steps > li.kt-kl { margin-top: 8px; padding: 6px 10px; border-radius: 8px; background: var(--card); border-left: 4px solid var(--good, #1f9d55); font-weight: 600; }
.kt-tt { display: flex; flex-wrap: wrap; gap: 6px; margin-top: 12px; padding-top: 10px; border-top: 1px solid var(--line); }
.ktx-card { max-width: 1180px; }
.ktx-grid { display: grid; grid-template-columns: minmax(0, 1.1fr) minmax(0, 1fr); gap: 18px; margin-top: 12px; }
@media (max-width: 860px) { .ktx-grid { grid-template-columns: 1fr; } }
.ktx-prev { position: sticky; top: 0; align-self: start; max-height: 82vh; overflow: auto; border: 1.5px dashed var(--line); border-radius: 12px; padding: 10px; background: var(--paper); }
.ktx-form .field { margin-bottom: 8px; } .ktx-form textarea, .ktx-form input[type=text] { width: 100%; box-sizing: border-box; }
.ktx-form textarea { font: 15px/1.55 var(--f-body); }
.ktx-where { gap: 10px; align-items: flex-end; }
.ktx-bar { margin: 4px 0 0; } .ktx-bar button { min-width: 34px; }
.ktx-d { border: 1.5px solid var(--line); border-radius: 12px; padding: 10px; margin: 8px 0; display: grid; gap: 6px; background: var(--card); }
.ktx-v { display: grid; grid-template-columns: 1fr 1fr auto; gap: 6px; align-items: start; }
@media (max-width: 560px) { .ktx-v { grid-template-columns: 1fr; } }
.ktx-chk { font-size: 14px; color: var(--muted); display: inline-flex; gap: 6px; align-items: center; }
.ktx-img { display: block; max-width: 100%; max-height: 160px; margin-top: 6px; border-radius: 8px; }
'''
rep('.kt-empty { padding: 14px; color: var(--muted); }', '.kt-empty { padding: 14px; color: var(--muted); }' + CSS)

# ---- thay ktRender + ktOpenAll ----
i0 = s.index("function ktRender() {"); i1 = s.index('$("ktSearch").addEventListener("input"', i0)
oa0 = s.index('$("ktOpenAll").addEventListener("click"', i1); oa1 = s.index("\n", oa0) + 1

JS = r'''/* ===== Sổ tay kiến thức: bài chi tiết + giáo viên cập nhật (ktx) ===== */
(() => { try { const h = document.createElement("div"); h.setAttribute("aria-hidden", "true"); h.style.cssText = "position:absolute;width:0;height:0;overflow:hidden"; h.innerHTML = KT_DEFS; document.body.appendChild(h); } catch (e) {} })();
const KTX = { all: [], sub: null, E: null };
const ktSk = () => { const p = (auth && auth.profile) || {}; return String(p.schoolKey || (p.school && typeof schKey === "function" ? schKey(p.school) : "") || ""); };
const ktHash = (t) => { let h = 5381; for (const c of String(t)) h = ((h * 33) ^ c.charCodeAt(0)) >>> 0; return h.toString(36); };
/** Văn bản của giáo viên → HTML an toàn (giữ $…$ cho MathJax, **đậm**, xuống dòng). */
const ktTxt = (t) => esc(String(t || "")).replace(/\*\*(.+?)\*\*/g, "<b>$1</b>").replace(/\n/g, "<br>");
/** HTML có sẵn → văn bản để sửa. */
function ktPlain(h) { const d = document.createElement("div"); d.innerHTML = String(h || "").replace(/<br\s*\/?>/gi, "\n").replace(/<b>([\s\S]*?)<\/b>/gi, "**$1**"); return d.textContent; }
function ktxSubscribe() {
  if (KTX.sub || !db || auth.kind === "local") return;
  try { KTX.sub = db.collection("ktx").onSnapshot((snap) => { KTX.all = snap.docs.map((x) => ({ id: x.id, ...(x.data() || {}) })); if (!$("view-learn").hidden && LN.s === "kt") ktRender(); }, () => {}); } catch (e) {}
}
function ktxMine() {
  const sk = ktSk();
  return KTX.all.filter((d) => d && d.g && (!FB || !sk || !d.sk || d.sk === sk));
}
function ktImgHTML(src) { const u = safeSrc(src); return u ? `<img class="kt-fig-img" alt="Hình minh hoạ" loading="lazy" src="${esc(u)}">` : ""; }
function ktFromDoc(d, u) {
  const own = { t: d.t ? ktTxt(d.t) : "", k: (d.k || []).filter((x) => String(x).trim()).map(ktTxt),
    d: (d.d || []).map((x) => ({ t: ktTxt(x.t), m: ktTxt(x.m), v: (x.v || []).map((e) => { const ls = String(e.a || "").split("\n").map((y) => y.trim()).filter(Boolean); return [ktTxt(e.q), ls.length > 1 ? ls.map(ktTxt) : ktTxt(e.a)]; }) })).filter((x) => x.t || x.m || x.v.length) };
  const fig = (d.img ? ktImgHTML(d.img) : "") + (u && d.keepFig !== false ? u.f || "" : "");
  return { t: own.t || (u ? u.t : "Bài mới"), k: own.k.length ? own.k : (u ? u.k : []), f: fig, d: own.d.length ? own.d : (u ? u.d : []) };
}
/** Dữ liệu một lớp: bài có sẵn + bản sửa / bài mới của giáo viên. */
function ktData(g) {
  const xs = ktxMine().filter((d) => String(d.g) === String(g)), ov = new Map();
  xs.filter((d) => d.base).forEach((d) => { const o = ov.get(d.base); if (!o || (+d.updatedAt || 0) > (+o.updatedAt || 0)) ov.set(d.base, d); });
  const chs = (KT_TOAN[g] || []).map((c, ci) => ({ t: c.t, k: c.k, f: c.f, key: "c" + ci, ci, units: (c.u || []).map((u, ui) => {
    const base = g + ":" + ci + ":" + ui, d = ov.get(base);
    return d ? { ...ktFromDoc(d, u), key: base, base, u, doc: d, src: "o", hide: !!d.hide } : { ...u, key: base, base, u, src: "b" };
  }) }));
  const extra = new Map();
  xs.filter((d) => !d.base).sort((a, b) => (+a.createdAt || 0) - (+b.createdAt || 0)).forEach((d) => {
    const unit = { ...ktFromDoc(d, null), key: d.id, doc: d, src: "n", hide: !!d.hide };
    const ch = chs[+d.ch];
    if (d.ch !== undefined && d.ch !== null && +d.ch >= 0 && ch) { ch.units.push(unit); return; }
    const t = String(d.chT || "Bài bổ sung của giáo viên").trim();
    if (!extra.has(t)) extra.set(t, { t, k: [], f: "", key: "n" + ktHash(t), ci: -1, units: [], extra: true });
    extra.get(t).units.push(unit);
  });
  return chs.concat([...extra.values()]);
}
/** Lời giải nhiều bước: "#…" tiêu đề phần, "Vậy…" kết luận, còn lại đánh số Bước 1, 2… */
function ktSteps(a) {
  if (!Array.isArray(a)) return a || "";
  let n = 0;
  return `<ol class="kt-steps">` + a.map((x) => x.startsWith("#") ? (n = 0, `<li class="kt-sh">${x.slice(1)}</li>`) : /^Vậy\b/.test(x) ? `<li class="kt-kl">${x}</li>` : `<li><b class="kt-bn">Bước ${++n}.</b> ${x}</li>`).join("") + `</ol>`;
}
const ktAPlain = (a) => Array.isArray(a) ? a.map(ktPlain).join("\n") : ktPlain(a);
const ktUnitText = (u) => ktStrip([u.t, ...(u.k || []), ...(u.d || []).flatMap((x) => [x.t, x.m, ...(x.v || []).flat()])].join(" "));
function ktUnitBody(u) {
  const k = (u.k || []).length ? `<h4>📌 Kiến thức cần nhớ</h4><ul>${u.k.map((x) => "<li>" + x + "</li>").join("")}</ul>` : "";
  const f = u.f ? `<figure class="kt-figbox">${u.f}<figcaption></figcaption></figure>` : "";
  let n = 0;
  const ds = (u.d || []).length ? `<h4>✍️ Các dạng bài tập</h4>` + u.d.map((x, i) => `<div class="kt-dang"><div class="kt-dt">Dạng ${i + 1}. ${x.t || ""}</div>${x.m ? `<div class="kt-pp"><b>Phương pháp:</b> ${x.m}</div>` : ""}${(x.v || []).map((e) => `<div class="kt-ex"><b>Ví dụ ${++n}.</b> ${e[0] || ""}${e[1] ? `<details class="kt-sol"><summary>Xem lời giải chi tiết</summary><div>${ktSteps(e[1])}</div></details>` : ""}</div>`).join("")}</div>`).join("") : "";
  return k + f + ds || `<div class="kt-empty">Bài này chưa có nội dung.</div>`;
}
function ktCaption(el) { const svg = el.querySelector(".kt-figbox > svg"), fc = el.querySelector("figcaption"); if (fc) fc.textContent = svg ? svg.getAttribute("aria-label") || "" : ""; }
function ktRender() {
  const box = $("ktList"), gb = $("ktGrades"), T = isTeacher();
  $("ktNew").hidden = !T || curSubject !== "Toán"; $("ktTeachHint").hidden = $("ktNew").hidden;
  if (curSubject !== "Toán") { gb.innerHTML = ""; box.innerHTML = `<div class="empty"><b>Sổ tay hiện có sẵn cho môn Toán lớp 6–12</b>Chọn môn Toán ở nút “Môn” phía trên để xem sổ tay kiến thức.</div>`; return; }
  ktxSubscribe();
  if (!LN.g) LN.g = ktGradeDefault();
  gb.innerHTML = Object.keys(KT_TOAN).map((g) => `<button type="button" data-g="${g}" class="${g === LN.g ? "on" : ""}" aria-checked="${g === LN.g}">Lớp ${g}</button>`).join("");
  gb.querySelectorAll("button").forEach((b) => b.onclick = () => { LN.g = b.dataset.g; try { localStorage.setItem("gquiz-kt-g", LN.g); } catch (e) {} ktRender(); });
  const wasOpen = new Set([...box.querySelectorAll("details[open][data-k]")].map((d) => d.dataset.k));
  const q = ktNorm(LN.q.trim());
  const chs = ktData(LN.g).map((c) => {
    const units = c.units.filter((u) => T || !u.hide);
    if (!q) return { ...c, units, hits: null };
    const chHit = ktNorm(c.t + " " + ktStrip(c.k.join(" "))).includes(q), hits = new Set(units.filter((u) => ktNorm(ktUnitText(u)).includes(q)).map((u) => u.key));
    return chHit || hits.size ? { ...c, units: chHit ? units : units.filter((u) => hits.has(u.key)), hits } : null;
  }).filter((c) => c && (c.units.length || c.k.length));
  box.innerHTML = chs.length ? "" : `<div class="kt-empty">Không tìm thấy nội dung phù hợp trong sổ tay lớp ${esc(LN.g)}.</div>`;
  chs.forEach((c, i) => {
    const d = document.createElement("details"); d.className = "kt-ch"; d.dataset.k = LN.g + "/" + c.key;
    d.open = !!(q || wasOpen.has(d.dataset.k) || (i === 0 && !box.dataset.touched));
    d.innerHTML = `<summary><span class="kt-cht"></span><span class="kt-badge">${c.units.length} bài</span></summary><div class="kt-body"></div>`;
    d.querySelector(".kt-cht").textContent = c.t;
    const body = d.querySelector(".kt-body");
    if (c.k.length) {
      const sm = document.createElement("details"); sm.className = "kt-sum"; sm.dataset.k = d.dataset.k + "/sum"; sm.open = wasOpen.has(sm.dataset.k) || !c.units.length;
      sm.innerHTML = `<summary>📋 Tóm tắt chương</summary><div class="kt-sumb kt-ub"><ul>${c.k.map((x) => "<li>" + x + "</li>").join("")}</ul>${c.f ? `<figure class="kt-figbox">${c.f}<figcaption></figcaption></figure>` : ""}</div>`;
      ktCaption(sm); body.appendChild(sm); typeset(sm.querySelector(".kt-sumb"));
    }
    c.units.forEach((u, j) => {
      const ud = document.createElement("details"); ud.className = "kt-unit" + (u.hide ? " hid" : ""); ud.dataset.k = LN.g + "/u/" + u.key;
      ud.open = wasOpen.has(ud.dataset.k) || !!(q && c.hits && c.hits.has(u.key));
      const badge = u.src === "n" ? `<span class="kt-badge new">GV thêm</span>` : u.src === "o" && (u.doc.t || (u.doc.k || []).length || (u.doc.d || []).length || u.doc.img || u.doc.keepFig === false) ? `<span class="kt-badge upd">GV cập nhật</span>` : "";
      ud.innerHTML = `<summary><span class="kt-un">Bài ${j + 1}.</span><span class="kt-ut">${u.t}</span>${badge}${u.hide ? `<span class="kt-badge hid">Đang ẩn với HS</span>` : ""}</summary><div class="kt-ub"></div>`;
      const ub = ud.querySelector(".kt-ub");
      const fill = () => {
        if (ud.__f) return; ud.__f = 1; ub.innerHTML = ktUnitBody(u); ktCaption(ub);
        if (T) {
          const tt = document.createElement("div"); tt.className = "kt-tt";
          tt.innerHTML = `<button type="button" class="btn small" data-a="edit">✏️ Sửa bài</button><button type="button" class="btn small" data-a="hide">${u.hide ? "👁 Hiện với học sinh" : "🙈 Ẩn với học sinh"}</button>` +
            (u.src === "n" ? `<button type="button" class="btn small" data-a="del">🗑 Xoá bài</button>` : u.src === "o" ? `<button type="button" class="btn small" data-a="restore">↩️ Khôi phục bản gốc</button>` : "");
          tt.onclick = (e) => { const b = e.target.closest("button[data-a]"); if (b) ktAct(b.dataset.a, u, c); };
          ub.appendChild(tt);
        }
        typeset(ub);
      };
      ud.addEventListener("toggle", () => { box.dataset.touched = "1"; if (ud.open) fill(); });
      body.appendChild(ud); if (ud.open) fill();
      if (/\$/.test(u.t)) typeset(ud.querySelector(".kt-ut"));
    });
    d.addEventListener("toggle", () => { box.dataset.touched = "1"; });
    box.appendChild(d);
  });
}
function ktDocFor(u, c) { return u.doc ? { ...u.doc } : { g: String(LN.g), ch: c.ci, base: u.base, hide: false, keepFig: true, t: "", k: [], d: [], img: "" }; }
async function ktWrite(doc, id) {
  if (!db || auth.kind === "local") { toast("Cần kết nối dữ liệu (đăng nhập tài khoản giáo viên) để lưu sổ tay."); return false; }
  const out = { ...doc }; delete out.id;
  out.sk = out.sk || ktSk(); out.by = auth.id || ""; out.byName = String(auth.name || "").slice(0, 60); out.updatedAt = Date.now(); out.createdAt = out.createdAt || out.updatedAt;
  try { await db.doc("ktx/" + id).set(out); } catch (e) { toast("Không lưu được: " + (e && e.message || e)); return false; }
  const i = KTX.all.findIndex((x) => x.id === id); const rec = { id, ...out }; if (i >= 0) KTX.all[i] = rec; else KTX.all.push(rec);
  return true;
}
async function ktRemove(id) {
  if (!db) return false;
  try { await db.doc("ktx/" + id).delete(); } catch (e) { toast("Không xoá được: " + (e && e.message || e)); return false; }
  KTX.all = KTX.all.filter((x) => x.id !== id); return true;
}
const ktOvId = (base) => "b-" + base.replace(/:/g, "-") + "-" + ktHash(ktSk() || "all");
async function ktAct(a, u, c) {
  if (a === "edit") return ktxOpen(u, c);
  if (a === "hide") { const doc = ktDocFor(u, c); doc.hide = !u.hide; if (await ktWrite(doc, u.doc ? u.doc.id : ktOvId(u.base))) { toast(doc.hide ? "Đã ẩn bài với học sinh" : "Học sinh đã thấy lại bài này"); ktRender(); } return; }
  if (a === "del") { if (!confirm("Xoá bài “" + ktPlain(u.t) + "” khỏi sổ tay?")) return; if (await ktRemove(u.doc.id)) { toast("Đã xoá bài"); ktRender(); } return; }
  if (a === "restore") { if (!confirm("Bỏ mọi chỉnh sửa và khôi phục bài gốc?")) return; if (await ktRemove(u.doc.id)) { toast("Đã khôi phục bản gốc"); ktRender(); } }
}

/* ---- Trình soạn bài (giáo viên) ---- */
const KTX_SNIP = [
  ["a/b", "\\dfrac{}{}"], ["√", "\\sqrt{}"], ["ⁿ√", "\\sqrt[n]{}"], ["x²", "^{}"], ["xₙ", "_{}"], ["≤", "\\le "], ["≥", "\\ge "], ["≠", "\\ne "], ["≈", "\\approx "], ["±", "\\pm "],
  ["·", "\\cdot "], ["×", "\\times "], ["π", "\\pi "], ["α", "\\alpha "], ["β", "\\beta "], ["Δ", "\\Delta "], ["∞", "\\infty "], ["°", "^\\circ"], ["∠", "\\widehat{}"], ["△", "\\triangle "],
  ["∥", "\\parallel "], ["⊥", "\\perp "], ["AB→", "\\overrightarrow{}"], ["∈", "\\in "], ["∉", "\\notin "], ["⊂", "\\subset "], ["∪", "\\cup "], ["∩", "\\cap "], ["ℝ", "\\mathbb{R}"], ["∅", "\\varnothing "],
  ["⇒", "\\Rightarrow "], ["⇔", "\\Leftrightarrow "], ["{ hệ", "\\begin{cases}  \\\\  \\end{cases}"], ["[ tuyển", "\\left[\\begin{array}{l}  \\\\  \\end{array}\\right."], ["|x|", "\\left|  \\right|"], ["( )", "\\left(  \\right)"],
  ["lim", "\\lim\\limits_{x\\to } "], ["∫", "\\int_{}^{} \\,dx"], ["∑", "\\sum_{i=1}^{n} "], ["log", "\\log_{} "], ["ln", "\\ln "], ["sin", "\\sin "], ["cos", "\\cos "], ["tan", "\\tan "], ["Cₙᵏ", "\\mathrm{C}_{n}^{k}"], ["Aₙᵏ", "\\mathrm{A}_{n}^{k}"], ["vế", "\\text{}"],
];
let ktxField = null;
function ktxInsert(snip) {
  const f = ktxField && ktxField.isConnected ? ktxField : $("ktxK");
  const v = f.value, s0 = f.selectionStart ?? v.length, s1 = f.selectionEnd ?? v.length, sel = v.slice(s0, s1);
  const inside = ((v.slice(0, s0).match(/(?<!\\)\$/g) || []).length % 2) === 1;
  let body = snip, cur = snip.indexOf("{}") >= 0 ? snip.indexOf("{}") + 1 : snip.indexOf("  ") >= 0 ? snip.indexOf("  ") + 1 : snip.length;
  if (sel && cur < snip.length) { body = snip.slice(0, cur) + sel + snip.slice(cur); cur += sel.length; }
  const ins = inside ? body : "$" + body + "$";
  f.value = v.slice(0, s0) + ins + v.slice(s1);
  const caret = s0 + (inside ? 0 : 1) + cur;
  f.focus(); f.setSelectionRange(caret, caret);
  f.dispatchEvent(new Event("input", { bubbles: true }));
}
$("ktxBar").innerHTML = KTX_SNIP.map(([l, s], i) => `<button type="button" data-i="${i}" title="${esc(s.trim())}">${esc(l)}</button>`).join("");
$("ktxBar").addEventListener("mousedown", (e) => e.preventDefault());
$("ktxBar").addEventListener("click", (e) => { const b = e.target.closest("button"); if (b) ktxInsert(KTX_SNIP[+b.dataset.i][1]); });
$("ktxModal").addEventListener("focusin", (e) => { if (e.target.matches("textarea, input[type=text]")) ktxField = e.target; });
function ktxVRow(v) {
  const r = document.createElement("div"); r.className = "ktx-v";
  r.innerHTML = `<textarea class="ktx-vq" rows="4" placeholder="Đề bài ví dụ"></textarea><textarea class="ktx-va" rows="4" placeholder="Lời giải: mỗi dòng một bước; dòng bắt đầu bằng “Vậy” là kết luận; dòng bắt đầu bằng # là tiêu đề phần a), b)"></textarea><button type="button" class="btn small" data-x="del-v" title="Xoá ví dụ">✕</button>`;
  r.querySelector(".ktx-vq").value = v.q || ""; r.querySelector(".ktx-va").value = v.a || ""; return r;
}
function ktxDBlock(x) {
  const b = document.createElement("div"); b.className = "ktx-d";
  b.innerHTML = `<div class="row"><b class="ktx-dn"></b><span class="spacer"></span><button type="button" class="btn small" data-x="del-d">Xoá dạng</button></div><input type="text" class="ktx-dt" maxlength="160" placeholder="Tên dạng, ví dụ: Giải phương trình bậc hai"><textarea class="ktx-dm" rows="2" placeholder="Phương pháp giải"></textarea><div class="ktx-vs"></div><div><button type="button" class="btn small" data-x="add-v">＋ Thêm ví dụ</button></div>`;
  b.querySelector(".ktx-dt").value = x.t || ""; b.querySelector(".ktx-dm").value = x.m || "";
  const vs = b.querySelector(".ktx-vs"); (x.v && x.v.length ? x.v : [{}]).forEach((v) => vs.appendChild(ktxVRow(v)));
  return b;
}
function ktxNum() { [...$("ktxDs").children].forEach((b, i) => b.querySelector(".ktx-dn").textContent = "Dạng " + (i + 1)); }
$("ktxDs").addEventListener("click", (e) => {
  const b = e.target.closest("button[data-x]"); if (!b) return; const blk = b.closest(".ktx-d");
  if (b.dataset.x === "del-d") blk.remove(); else if (b.dataset.x === "add-v") blk.querySelector(".ktx-vs").appendChild(ktxVRow({})); else if (b.dataset.x === "del-v") b.closest(".ktx-v").remove();
  ktxNum(); ktxPreview();
});
$("ktxAddD").onclick = () => { $("ktxDs").appendChild(ktxDBlock({})); ktxNum(); ktxPreview(); $("ktxDs").lastElementChild.querySelector(".ktx-dt").focus(); };
function ktxChOptions(g, sel) {
  const chs = KT_TOAN[g] || [], extra = [...new Set(ktxMine().filter((d) => String(d.g) === String(g) && !d.base && !(+d.ch >= 0)).map((d) => String(d.chT || "").trim()).filter(Boolean))];
  $("ktxCh").innerHTML = chs.map((c, i) => `<option value="c:${i}">${esc(c.t)}</option>`).join("") + extra.map((t) => `<option value="n:${esc(t)}">${esc(t)} (GV tạo)</option>`).join("") + `<option value="new">＋ Chương / chuyên đề mới…</option>`;
  if (sel) $("ktxCh").value = sel; if ($("ktxCh").selectedIndex < 0) $("ktxCh").selectedIndex = 0;
  $("ktxChNewWrap").hidden = $("ktxCh").value !== "new";
}
$("ktxG").innerHTML = Object.keys(KT_TOAN).map((g) => `<option value="${g}">Lớp ${g}</option>`).join("");
$("ktxG").onchange = () => ktxChOptions($("ktxG").value);
$("ktxCh").onchange = () => { $("ktxChNewWrap").hidden = $("ktxCh").value !== "new"; if ($("ktxCh").value === "new") $("ktxChNew").focus(); };
function ktxImgUi() { const E = KTX.E; $("ktxImgDel").hidden = !E.img; $("ktxKeepWrap").hidden = !E.base; }
$("ktxImg").onchange = async () => {
  const f = $("ktxImg").files[0]; $("ktxImg").value = ""; if (!f) return;
  if (!/^image\//.test(f.type)) return toast("Hãy chọn tệp ảnh");
  try { KTX.E.img = await blobToDataUrl(f); KTX.E.imgNew = true; ktxImgUi(); ktxPreview(); } catch (e) { toast("Không đọc được ảnh"); }
};
$("ktxImgDel").onclick = () => { KTX.E.img = ""; ktxImgUi(); ktxPreview(); };
$("ktxKeep").onchange = () => ktxPreview();
function ktxRead() {
  const lines = (t) => String(t || "").split("\n").map((x) => x.trim()).filter(Boolean);
  const d = [...$("ktxDs").children].map((b) => ({ t: b.querySelector(".ktx-dt").value.trim(), m: b.querySelector(".ktx-dm").value.trim(),
    v: [...b.querySelectorAll(".ktx-v")].map((r) => ({ q: r.querySelector(".ktx-vq").value.trim(), a: r.querySelector(".ktx-va").value.trim() })).filter((v) => v.q || v.a) })).filter((x) => x.t || x.m || x.v.length);
  return { t: $("ktxT").value.trim(), k: lines($("ktxK").value), d, img: KTX.E.img || "", keepFig: KTX.E.base ? $("ktxKeep").checked : false, hide: $("ktxHide").checked };
}
let ktxPT = 0;
function ktxPreview() {
  clearTimeout(ktxPT);
  ktxPT = setTimeout(() => {
    const E = KTX.E; if (!E) return; const r = ktxRead();
    const u = ktFromDoc({ ...r, img: r.img && (safeSrc(r.img) ? r.img : "") }, E.u || null);
    if (!r.t && !E.u) u.t = "(chưa có tên bài)";
    const p = $("ktxPrev"); p.innerHTML = `<div class="kt-dt" style="margin:4px 0 6px">${u.t}</div>` + ktUnitBody(u); ktCaption(p);
    p.querySelectorAll("details.kt-sol").forEach((x) => x.open = true); typeset(p);
  }, 350);
}
$("ktxModal").addEventListener("input", (e) => { if (!e.target.closest("#ktxBar")) ktxPreview(); });
function ktxOpen(u, c) {
  if (!isTeacher()) return;
  const E = KTX.E = { u: u && u.u || null, base: u && u.base || "", doc: u && u.doc || null, c: c || null, img: (u && u.doc && u.doc.img) || "", imgNew: false };
  const doc = E.doc || {};
  $("ktxTitle").textContent = !u ? "Soạn bài mới" : E.base ? "Sửa bài trong sổ tay" : "Sửa bài của giáo viên";
  $("ktxHint").textContent = E.base ? "Thay đổi áp dụng cho học sinh trường của thầy cô. Có thể bấm “Khôi phục bản gốc” bất cứ lúc nào." : "Bài mới sẽ hiện trong sổ tay của học sinh ngay sau khi lưu.";
  const g = doc.g || LN.g || "9"; $("ktxG").value = g; $("ktxG").disabled = !!E.base || !!E.doc; $("ktxCh").disabled = !!E.base;
  ktxChOptions(g, E.base ? "c:" + c.ci : E.doc ? (+doc.ch >= 0 ? "c:" + doc.ch : "n:" + (doc.chT || "")) : (c && c.ci >= 0 ? "c:" + c.ci : c && c.extra ? "n:" + c.t : ""));
  $("ktxChNew").value = "";
  const src = E.base && !doc.t && !(doc.k || []).length && !(doc.d || []).length ? E.u : null;
  $("ktxT").value = src ? ktPlain(src.t) : (doc.t || ktPlain(u && u.t || ""));
  $("ktxK").value = src ? src.k.map(ktPlain).join("\n") : (doc.k && doc.k.length ? doc.k.join("\n") : E.u ? E.u.k.map(ktPlain).join("\n") : "");
  const ds = src ? src.d.map((x) => ({ t: ktPlain(x.t), m: ktPlain(x.m), v: x.v.map((e) => ({ q: ktPlain(e[0]), a: ktAPlain(e[1]) })) }))
    : doc.d && doc.d.length ? doc.d : E.u ? E.u.d.map((x) => ({ t: ktPlain(x.t), m: ktPlain(x.m), v: x.v.map((e) => ({ q: ktPlain(e[0]), a: ktAPlain(e[1]) })) })) : [{}];
  $("ktxDs").innerHTML = ""; ds.forEach((x) => $("ktxDs").appendChild(ktxDBlock(x))); ktxNum();
  $("ktxKeep").checked = doc.keepFig !== false; $("ktxHide").checked = !!doc.hide;
  $("ktxMsg").textContent = ""; ktxImgUi();
  $("ktxModal").hidden = false; ktxField = $("ktxT"); ktxPreview(); setTimeout(() => $("ktxT").focus(), 50);
}
function ktxClose() { $("ktxModal").hidden = true; KTX.E = null; }
$("ktxClose").onclick = ktxClose; $("ktxCancel").onclick = ktxClose;
$("ktxModal").addEventListener("keydown", (e) => { if (e.key === "Escape") ktxClose(); });
$("ktNew").onclick = () => ktxOpen(null, null);
$("ktxSave").onclick = async () => {
  const E = KTX.E; if (!E) return; const r = ktxRead(), msg = $("ktxMsg"); msg.textContent = "";
  if (!E.base && !r.t) { msg.textContent = "Hãy nhập tên bài."; $("ktxT").focus(); return; }
  if (!E.base && !r.k.length && !r.d.length) { msg.textContent = "Hãy nhập kiến thức hoặc ít nhất một dạng bài tập."; return; }
  const chv = $("ktxCh").value;
  if (!E.base && chv === "new" && !$("ktxChNew").value.trim()) { msg.textContent = "Hãy nhập tên chương mới."; $("ktxChNew").focus(); return; }
  if (JSON.stringify({ ...r, img: "" }).length > 200000) { msg.textContent = "Nội dung quá dài, hãy chia thành nhiều bài."; return; }
  const btn = $("ktxSave"); btn.disabled = true; btn.textContent = "Đang lưu…";
  try {
    let img = r.img;
    if (img && E.imgNew) img = await persistImage(img, 300000) || "";
    const doc = { ...(E.doc || {}), ...r, img, g: String($("ktxG").value) };
    if (E.base) { doc.base = E.base; doc.ch = E.c ? E.c.ci : +E.base.split(":")[1]; doc.chT = ""; }
    else if (chv.startsWith("c:")) { doc.ch = +chv.slice(2); doc.chT = ""; doc.base = ""; }
    else { doc.ch = -1; doc.chT = chv === "new" ? $("ktxChNew").value.trim().slice(0, 120) : chv.slice(2); doc.base = ""; }
    const id = E.doc ? E.doc.id : E.base ? ktOvId(E.base) : "u-" + Date.now().toString(36) + Math.random().toString(36).slice(2, 7);
    if (await ktWrite(doc, id)) { ktxClose(); LN.g = doc.g; toast("Đã lưu vào sổ tay — học sinh sẽ thấy ngay"); ktRender(); }
  } finally { btn.disabled = false; btn.textContent = "💾 Lưu cho học sinh"; }
};
'''
OPENALL = '$("ktOpenAll").addEventListener("click", () => { const all = [...$("ktList").querySelectorAll("details.kt-ch, details.kt-unit")], open = !all.every((d) => d.open); all.forEach((d) => d.open = open); $("ktOpenAll").textContent = open ? "Thu gọn tất cả" : "Mở tất cả"; });\n'
s = s[:i0] + JS + s[i1:oa0] + OPENALL + s[oa1:]
open(P, "w", encoding="utf-8").write(s); print("learn2 ok")
