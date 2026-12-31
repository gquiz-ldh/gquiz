/* ===== Sổ tay: đọc xong luyện ngay =====
   Mỗi bài có nút “Luyện 5 câu bài này”: câu điền khuyết (từ kiến thức cần nhớ) và câu tự luận mức dễ (từ ví dụ trong bài), câu nào cũng có nút Gợi ý.
   Kết quả lưu trong skills/<uid>.kt (cùng tài liệu bản đồ năng lực, luật Firestore đã cho học sinh ghi của mình, giáo viên đọc).
   Vững = đúng từ 80%. Lần đầu vững một bài được KTP_TOK token. Giáo viên xem tiến độ theo lớp và giao bài (ktx, asg=1). */
const KTP_N = 5, KTP_OK = 0.8, KTP_TOK = 10, KTP_MAX = 400;
const KTP = { run: null, cls: "", asgFor: null };
try { KTP.cls = localStorage.getItem("gquiz-ktp-cls") || ""; } catch (e) {}
const ktpKey = (u, g = LN.g, s = curSubject) => (s + "|" + g + "|" + u.key).slice(0, 140);
const ktpTitle = (u) => ktPlain(u.t).replace(/^\s*(bài|unit|chủ đề)\s*\d+[.:]?\s*/i, "");
/* ví dụ trong bài → câu tự kiểm tra (đề, lời giải) */
/* ví dụ trong bài → câu tự kiểm tra MỨC DỄ: ít bước, đề ngắn, ví dụ đầu của dạng đầu được ưu tiên */
const ktpRealSteps = (a) => Array.isArray(a) ? a.filter((x) => !x.startsWith("#") && !/^Vậy\b/.test(x)) : [];
function ktpExamples(u) {
  const out = [];
  (u.d || []).forEach((x, di) => (x.v || []).forEach((e, vi) => {
    if (!e || !e[0]) return;
    const ns = Array.isArray(e[1]) ? ktpRealSteps(e[1]).length : 3, ql = ktPlain(e[0]).length, al = Array.isArray(e[1]) ? ktPlain(e[1].join(" ")).length : ktPlain(e[1] || "").length;
    out.push({ ex: 1, q: e[0], a: e[1], dt: x.t || "", m: x.m || "", sc: ns + ql / 120 + al / 400 + vi * 0.6 + di * 0.25 });
  }));
  out.sort((a, b) => a.sc - b.sc);
  const easy = out.filter((x) => Array.isArray(x.a) && ktpRealSteps(x.a).length <= 4 && ktPlain(x.q).length <= 320);
  return easy.length ? easy : out.slice(0, 1);
}
/* gợi ý cho một bước: chỉ nêu việc cần làm, giấu kết quả */
function ktpStepHint(x) {
  let inM = false;
  for (let k = 0; k < x.length; k++) { const ch = x[k]; if (ch === "$") { inM = !inM; continue; } if (inM) continue; if ((ch === ":" || ch === "⇒" || ch === "→") && k >= 6) return x.slice(0, k).trim() + " …"; }
  const p = x.indexOf("$"); if (p >= 12) return x.slice(0, p).trim().replace(/[,;]$/, "") + " …";
  const m = /^\$([^$]*?)=/.exec(x); if (m && m[1].trim()) return "Tính $" + m[1].trim() + " = \\ldots$";
  if (/^\$/.test(x)) return "Viết biểu thức / phương trình của bước này rồi biến đổi tiếp.";
  const c = x.search(/[;,]/); if (c >= 15) return x.slice(0, c).trim() + " …";
  const w = ktPlain(x).split(/\s+/); return w.length > 6 ? w.slice(0, Math.ceil(w.length / 2)).join(" ") + " …" : "Nhớ lại kiến thức cần nhớ của bài để làm bước này.";
}
/* “Kiến thức cần nhớ” → câu điền khuyết 4 phương án: che thuật ngữ in đậm, phương án nhiễu là thuật ngữ khác cùng chương */
const KTP_LABEL = /^(khái niệm|định nghĩa|tính chất|ví dụ|lưu ý|chú ý|cách|từ vựng|ngữ pháp|kí hiệu|ký hiệu|công thức|phân loại|ứng dụng|đặc điểm|cấu tạo|ý nghĩa|nhận biết|dấu hiệu|nhận xét|kết luận|quy tắc|quy luật|biểu hiện|kiểm tra|cách dùng|cách làm|thí dụ|các bước|bước|mẹo|ghi nhớ|tóm tắt|nội dung|vai trò|nguyên nhân|kết quả|hệ quả|bối cảnh|diễn biến)/i;
const ktpTerms = (h) => [...String(h || "").matchAll(/<b>([^<]{2,60})<\/b>/g)].map((m) => m[1].trim()).filter((t) => t.length >= 2 && !/[.:;]$/.test(t) && !KTP_LABEL.test(ktPlain(t).trim()) && !/^[\d\s.,%]+$/.test(t));
/* thuật ngữ học sinh gõ được: không có công thức, tối đa 4 từ, 28 kí tự */
const ktpTypable = (t) => { const p = ktPlain(t).trim(); return !/[$\\{}_^]/.test(t) && p.length >= 2 && p.length <= 28 && p.split(/\s+/).length <= 4; };
function ktpCloze(u, c) {
  const pool = new Set(); (c.units || []).forEach((x) => (x.k || []).forEach((k) => ktpTerms(k).forEach((t) => pool.add(t)))); (c.k || []).forEach((k) => ktpTerms(k).forEach((t) => pool.add(t)));
  const all = [...pool], out = [];
  const up = (t) => { const ch = ktPlain(t).trim().charAt(0); return ch && ch === ch.toUpperCase() && ch !== ch.toLowerCase(); };
  for (const k of u.k || []) {
    const ts = ktpTerms(k); let used = 0;
    for (const t of ts) {
      if (used >= 2) break;
      if (!ktpTypable(t)) continue;
      if (k.includes("<b>" + t + "</b>:") && (t.includes(",") || ktPlain(t).trim().split(/\s+/).length <= 1)) continue;
      const pl = ktPlain(t).toLowerCase(), L = pl.length, kp = ktPlain(k).toLowerCase();
      const ds = all.filter((x) => { const xp = ktPlain(x).toLowerCase(); return xp !== pl && !xp.includes(pl) && !pl.includes(xp) && !kp.includes(xp) && xp.length >= L * 0.4 && xp.length <= L * 2.5 + 4 && up(x) === up(t); });
      for (let i = ds.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [ds[i], ds[j]] = [ds[j], ds[i]]; }
      let stem = k.split("<b>" + t + "</b>").join('<b class="ktp-gap">……</b>');
      if (L >= 4) stem = stem.split(t).join("……");
      if (ktPlain(stem).replace(/…/g, "").trim().length < 15) continue;
      out.push({ cz: 1, stem, ans: ktPlain(t).trim(), ds: ds.slice(0, 3), full: k }); used++;
    }
  }
  return out;
}
/* ví dụ có đáp số là một con số trong câu kết luận “Vậy …” → học sinh tự làm rồi điền đáp số */
function ktpNumAns(a) {
  if (!Array.isArray(a)) return null;
  const v = a.filter((x) => /^Vậy\b/.test(x)).pop(); if (!v || /\\(d?frac|sqrt|pi)|\^/.test(v)) return null;
  const re = /(^|[\s$=(:≈~])(-?\d+(?:\{,\}\d+|[.,]\d+)?)(?![\d_^{}\w])/g; let m, last = null;
  if (/±|\\pm|\d \d{3}\b|\d\{\\,\}\d/.test(v)) return null;
  const cands = [];
  while ((m = re.exec(v))) { const at = m.index + m[1].length; if (m[1] === "(" && v.charAt(at + m[2].length) === ")") continue; cands.push({ n: m[2], at }); }
  if (cands.length !== 1) return null;
  last = cands[0];
  const val = parseFloat(last.n.replace("{,}", ".").replace(",", "."));
  if (!isFinite(val)) return null;
  let stem = v.slice(0, last.at) + "\\boxed{\\;?\\;}" + v.slice(last.at + last.n.length);
  /* ô trống nằm ngoài công thức → dùng chữ */
  const before = v.slice(0, last.at), inMath = ((before.match(/\$/g) || []).length % 2) === 1;
  if (!inMath) stem = v.slice(0, last.at) + '<b class="ktp-gap">……</b>' + v.slice(last.at + last.n.length);
  return { val, shown: last.n.replace("{,}", ","), stem };
}
function ktpItems(u, c) {
  const shuf = (a) => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  const ex = ktpExamples(u).slice(0, 4).map((x) => { const n = ktpNumAns(x.a); return n ? { ...x, num: n } : x; });
  const exs = shuf(ex.filter((x) => x.num)).concat(shuf(ex.filter((x) => !x.num)));
  const cz = shuf(ktpCloze(u, c));
  const nEx = Math.min(exs.length, Math.max(2, KTP_N - cz.length)), nCz = Math.min(cz.length, KTP_N - nEx);
  return shuf(cz.slice(0, nCz)).concat(exs.slice(0, nEx));
}
const ktpCan = (u, c) => ktpExamples(u).length > 0 || ktpCloze(u, c).length > 0;
/* ---- tiến độ của học sinh ---- */
function ktpMine() { try { const d = skEnsure(); if (!d.kt || typeof d.kt !== "object") d.kt = {}; return d.kt; } catch (e) { return {}; } }
function ktpSave(u, c, right, total) {
  if (!auth.id || auth.role === "guest" || isTeacher()) return { first: false };
  const d = skEnsure(); if (!d.kt || typeof d.kt !== "object") d.kt = {};
  const k = ktpKey(u), e = d.kt[k] || { s: curSubject, g: String(LN.g), n: ktpTitle(u).slice(0, 80), ch: ktPlain(c.t).slice(0, 60), tries: 0 };
  const ok = total > 0 && right / total >= KTP_OK, first = ok && !e.ok;
  e.tries = (+e.tries || 0) + 1; e.last = [right, total]; e.at = Date.now();
  if (!e.best || right / total > e.best[0] / e.best[1]) e.best = [right, total];
  if (ok) { e.ok = 1; if (!e.okAt) e.okAt = e.at; }
  e.weak = ok ? 0 : 1;
  d.kt[k] = e;
  const keys = Object.keys(d.kt); if (keys.length > KTP_MAX) keys.sort((a, b) => (d.kt[a].at || 0) - (d.kt[b].at || 0)).slice(0, keys.length - KTP_MAX).forEach((x) => delete d.kt[x]);
  d.updatedAt = Date.now(); skSaveLocal(); clearTimeout(SK.t); SK.t = setTimeout(skFlush, 1500);
  if (first && !e.tok && total >= 3) { e.tok = 1; try { Promise.resolve(tokEarn(KTP_TOK, "luyện vững bài " + e.n)).catch(() => {}); } catch (er) {} }
  return { first, ok };
}
function ktpBadge(u) {
  if (isTeacher()) { const st = ktpClassStat(u); if (!st || (!st.ok && !st.weak)) return ""; return `<span class="kt-badge ktp-cls" title="Lớp ${esc(KTP.cls || "tất cả")}: số học sinh đã vững / cần ôn">✓${st.ok}${st.weak ? ` · ⟳${st.weak}` : ""}</span>`; }
  const e = ktpMine()[ktpKey(u)]; if (!e) return "";
  return e.ok ? `<span class="kt-badge ktp-ok">✓ Đã vững</span>` : `<span class="kt-badge ktp-weak">⟳ Cần ôn</span>`;
}
function ktpChBadge(c) {
  if (isTeacher() || !c.units.length) return "";
  const m = ktpMine(), n = c.units.filter((u) => m[ktpKey(u)] && m[ktpKey(u)].ok).length;
  return n ? `<span class="kt-badge ktp-ok">${n}/${c.units.length} bài đã vững</span>` : "";
}
/* ---- giáo viên: tiến độ lớp ---- */
function ktpStudents() {
  try { skSubscribe(); } catch (e) {}
  const ppl = new Map(); (typeof profilesAll !== "undefined" ? profilesAll : []).concat(typeof accountsAll !== "undefined" ? accountsAll : []).forEach((p) => p && ppl.set(p.id, p));
  const mySk = FB && auth.profile ? String(auth.profile.schoolKey || "") : "";
  return (SK.all || []).filter((d) => d && (!FB || !mySk || !d.schoolKey || d.schoolKey === mySk)).map((d) => {
    const p = ppl.get(d.id) || {}; if (p.role === "teacher" || p.role === "pending") return null;
    return { id: d.id, name: p.name || d.name || "Học sinh", cls: p.cls || d.cls || "", kt: d.kt && typeof d.kt === "object" ? d.kt : {} };
  }).filter(Boolean);
}
const ktpInCls = (r) => !KTP.cls || exClsMatch(KTP.cls, r.cls);
function ktpClassStat(u) {
  const k = ktpKey(u), rows = ktpStudents().filter(ktpInCls);
  const ok = [], weak = [];
  rows.forEach((r) => { const e = r.kt[k]; if (!e) return; (e.ok ? ok : weak).push(r.name); });
  return { ok: ok.length, weak: weak.length, okN: ok, weakN: weak, all: rows.length };
}
/* ---- bài được giao (ktx, asg=1) ---- */
function ktpAsgAll() {
  const sk = ktSk();
  return (KTX.all || []).filter((d) => d && d.asg && (d.subj || "Toán") === curSubject && (!FB || !sk || !d.sk || d.sk === sk));
}
function ktpAsgMine() {
  const my = String((auth.profile && auth.profile.cls) || ""), now = Date.now();
  return ktpAsgAll().filter((d) => (!d.cls || exClsMatch(d.cls, my)) && (!d.due || d.due > now - 7 * 864e5));
}
async function ktpAssign(u, c) {
  const cls = prompt("Giao bài “" + ktpTitle(u) + "” cho lớp nào? (ví dụ 8A; gõ 8 để giao cả khối 8; để trống = mọi lớp)", KTP.cls || "");
  if (cls === null) return;
  const days = prompt("Hạn hoàn thành sau mấy ngày?", "7"); if (days === null) return;
  const due = Date.now() + Math.max(1, Math.min(60, parseInt(days, 10) || 7)) * 864e5;
  const doc = { asg: 1, subj: curSubject, ag: String(LN.g), ukey: u.key, k: ktpKey(u), ut: ktpTitle(u).slice(0, 120), ct: ktPlain(c.t).slice(0, 80), cls: String(cls).trim().replace(/^lớp\s*/i, "").slice(0, 20), due };
  if (await ktWrite(doc, "asg-" + ktHash(doc.k + "|" + doc.cls + "|" + Date.now()))) { toast("Đã giao bài cho " + (doc.cls ? exClsName(doc.cls).toLowerCase() : "mọi lớp")); ktRender(); }
}
const ktpDue = (ms) => new Date(ms).toLocaleDateString("vi-VN", { day: "2-digit", month: "2-digit" });
function ktpOpenUnit(g, ukey) {
  if (String(LN.g) !== String(g)) { LN.g = String(g); }
  ktRender();
  const ud = $("ktList").querySelector(`details.kt-unit[data-k="${CSS.escape(g + "/u/" + ukey)}"]`);
  if (!ud) { toast("Không tìm thấy bài này trong sổ tay (có thể đã bị ẩn hoặc xoá)"); return; }
  const ch = ud.closest("details.kt-ch"); if (ch) ch.open = true; ud.open = true;
  setTimeout(() => ud.scrollIntoView({ behavior: "smooth", block: "start" }), 50);
}
/* khung trên cùng của sổ tay: học sinh thấy bài được giao; giáo viên chọn lớp, xem bài giao và bài cần chữa */
function ktpTop(box, chs) {
  const wrap = document.createElement("div"); wrap.className = "ktp-top";
  if (!auth.id || auth.role === "guest") return;
  if (isTeacher()) {
    const rows = ktpStudents(), classes = [...new Set(rows.map((r) => r.cls).filter(Boolean))].sort((a, b) => a.localeCompare(b, "vi", { numeric: true }));
    if (KTP.cls && !classes.some((x) => exClsMatch(KTP.cls, x))) classes.unshift(KTP.cls);
    wrap.innerHTML = `<div class="row" style="gap:8px;align-items:center;flex-wrap:wrap"><b>📊 Tiến độ luyện bài của lớp</b><select id="ktpCls" aria-label="Chọn lớp"><option value="">Tất cả học sinh</option>${classes.map((x) => `<option value="${esc(x)}">Lớp ${esc(x)}</option>`).join("")}</select><span class="hint">Mỗi bài hiện ✓ số em đã vững · ⟳ số em cần ôn. Mở bài để xem tên và giao bài.</span></div><div class="ktp-alerts"></div><div class="ktp-asg"></div>`;
    const sel = wrap.querySelector("#ktpCls"); sel.value = KTP.cls; sel.onchange = () => { KTP.cls = sel.value; try { localStorage.setItem("gquiz-ktp-cls", KTP.cls); } catch (e) {} ktRender(); };
    const weak = []; (chs || []).forEach((c) => c.units.forEach((u) => { const st = ktpClassStat(u); if (st.weak >= 3 && st.weak >= (st.ok + st.weak) * 0.4) weak.push([st.weak, u, c]); }));
    weak.sort((a, b) => b[0] - a[0]);
    const al = wrap.querySelector(".ktp-alerts");
    if (weak.length) al.innerHTML = `<div class="notice warn" style="margin-top:8px">⚠️ Bài nên chữa lại trên lớp: ` + weak.slice(0, 3).map(([n, u]) => `<a href="#" data-u="${esc(u.key)}"><b>${esc(ktpTitle(u))}</b></a> (${n} em chưa vững)`).join(" · ") + `</div>`;
    al.onclick = (ev) => { const a = ev.target.closest("a[data-u]"); if (a) { ev.preventDefault(); ktpOpenUnit(LN.g, a.dataset.u); } };
    const asg = ktpAsgAll().filter((d) => String(d.ag) === String(LN.g)).sort((a, b) => (b.due || 0) - (a.due || 0)).slice(0, 8);
    const ab = wrap.querySelector(".ktp-asg");
    if (asg.length) {
      ab.innerHTML = `<div class="hint" style="margin-top:8px"><b>Bài đã giao (lớp ${esc(LN.g)}):</b></div>` + asg.map((d) => {
        const inC = rows.filter((r) => !d.cls || exClsMatch(d.cls, r.cls)), done = inC.filter((r) => r.kt[d.k] && r.kt[d.k].ok).length;
        return `<div class="ktp-asgrow"><a href="#" data-u="${esc(d.ukey)}">${esc(d.ut)}</a> · ${d.cls ? esc(exClsName(d.cls)) : "Mọi lớp"} · hạn ${ktpDue(d.due)}${d.due < Date.now() ? " (đã hết hạn)" : ""} · <b>${done}/${inC.length}</b> em đã vững <button type="button" class="btn small" data-del="${esc(d.id)}">Bỏ giao</button></div>`;
      }).join("");
      ab.onclick = async (ev) => {
        const a = ev.target.closest("a[data-u]"); if (a) { ev.preventDefault(); ktpOpenUnit(LN.g, a.dataset.u); return; }
        const b = ev.target.closest("button[data-del]"); if (b && confirm("Bỏ giao bài này?")) { if (await ktRemove(b.dataset.del)) { toast("Đã bỏ giao bài"); ktRender(); } }
      };
    }
  } else {
    const mine = ktpMine(), asg = ktpAsgMine().sort((a, b) => (a.due || 0) - (b.due || 0));
    if (!asg.length) return;
    wrap.innerHTML = `<b>📌 Bài thầy cô giao</b>` + asg.map((d) => {
      const ok = mine[d.k] && mine[d.k].ok;
      return `<div class="ktp-asgrow">${ok ? "✅" : "⬜"} <a href="#" data-g="${esc(d.ag)}" data-u="${esc(d.ukey)}">${esc(d.ut)}</a> · Lớp ${esc(d.ag)} · hạn ${ktpDue(d.due)}${!ok && d.due < Date.now() ? ` <span class="chip lv-kho">Quá hạn</span>` : ""}${ok ? ` <span class="chip lv-de">Đã vững</span>` : ""}</div>`;
    }).join("");
    wrap.onclick = (ev) => { const a = ev.target.closest("a[data-u]"); if (a) { ev.preventDefault(); ktpOpenUnit(a.dataset.g, a.dataset.u); } };
  }
  box.appendChild(wrap);
}
/* nút + bảng tiến độ trong thân bài */
function ktpAttach(ub, u, c) {
  const can = ktpCan(u, c), T = isTeacher();
  const bar = document.createElement("div"); bar.className = "ktp-bar";
  if (can) {
    bar.innerHTML = `<button type="button" class="btn primary small" data-a="go">🎯 Luyện ${KTP_N} câu bài này</button><span class="hint">Câu điền khuyết và tự luận theo kiến thức, ví dụ trong bài; câu nào cũng có gợi ý. Đúng từ ${Math.round(KTP_OK * KTP_N)}/${KTP_N} câu là đã vững${T ? "" : ` · lần đầu vững được +${KTP_TOK} token`}.</span>`;
  }
  if (T) {
    const st = ktpClassStat(u);
    const b2 = document.createElement("button"); b2.type = "button"; b2.className = "btn small"; b2.dataset.a = "asg"; b2.textContent = "📌 Giao bài này"; bar.appendChild(b2);
    const info = document.createElement("div"); info.className = "ktp-cls-info hint";
    info.innerHTML = `<b>${KTP.cls ? "Lớp " + esc(KTP.cls) : "Tất cả học sinh"}</b>: ✓ ${st.ok} em đã vững${st.okN.length ? " (" + st.okN.slice(0, 30).map(esc).join(", ") + ")" : ""} · ⟳ ${st.weak} em cần ôn${st.weakN.length ? " (" + st.weakN.slice(0, 30).map(esc).join(", ") + ")" : ""} · ${Math.max(0, st.all - st.ok - st.weak)} em chưa luyện.`;
    bar.appendChild(info);
  } else {
    const e = ktpMine()[ktpKey(u)];
    if (e && e.last) { const s = document.createElement("div"); s.className = "hint"; s.textContent = `Lần gần nhất: đúng ${e.last[0]}/${e.last[1]} câu${e.ok ? " · Em đã vững bài này ✓" : " · Đọc lại phần kiến thức rồi luyện lại nhé"}`; bar.appendChild(s); }
  }
  if (!bar.childNodes.length) return;
  bar.onclick = (ev) => { const b = ev.target.closest("button[data-a]"); if (!b) return; if (b.dataset.a === "go") ktpStart(u, c); else if (b.dataset.a === "asg") ktpAssign(u, c); };
  ub.insertBefore(bar, ub.querySelector(".kt-tt"));
}
/* ---- màn luyện ---- */
function ktpStart(u, c) {
  const items = ktpItems(u, c);
  if (!items.length) { toast("Bài này chưa có câu hỏi để luyện"); return; }
  mathReady().catch(() => {});
  KTP.run = { u, c, items, i: 0, right: 0, g: String(LN.g), subj: curSubject };
  $("ktpTitle").textContent = "🎯 " + ktpTitle(u);
  $("ktpModal").hidden = false; ktpShow();
}
function ktpShow() {
  const R = KTP.run, box = $("ktpBody"); if (!R) return;
  const it = R.items[R.i];
  $("ktpProg").textContent = `Câu ${R.i + 1}/${R.items.length} · đúng ${R.right}`;
  box.innerHTML = ""; $("ktpNext").hidden = true;
  const head = document.createElement("div"); head.className = "ktp-q";
  const fb = document.createElement("div"); fb.className = "ktp-fb";
  const done = (ok, extra) => {
    if (it.done) return; it.done = 1; it.ok = ok; if (ok) R.right++;
    fb.innerHTML = `<div class="notice ${ok ? "good" : "bad"}" style="margin-top:12px"><b>${ok ? "Chính xác!" : "Chưa đúng."}</b> <span class="ktp-ex"></span></div>`;
    if (extra) { const sp = fb.querySelector(".ktp-ex"); sp.appendChild(extra); typeset(sp); }
    $("ktpProg").textContent = `Câu ${R.i + 1}/${R.items.length} · đúng ${R.right}`;
    $("ktpNext").hidden = false; $("ktpNext").textContent = R.i + 1 < R.items.length ? "Câu tiếp →" : "Xem kết quả"; $("ktpNext").focus();
  };
  /* khung gợi ý dùng chung cho mọi câu */
  const hl = document.createElement("ol"); hl.className = "ktp-hints"; hl.hidden = true;
  const hb = document.createElement("button"); hb.type = "button"; hb.className = "btn"; let hn = 0, hints = [];
  const lab = () => { hb.textContent = hn ? `💡 Gợi ý tiếp (còn ${hints.length - hn})` : "💡 Gợi ý"; hb.hidden = it.done || hn >= hints.length; };
  hb.onclick = () => { const [t, x, fn] = hints[hn++]; const li = document.createElement("li"); li.innerHTML = `<b>${t}:</b> ${x}`; hl.appendChild(li); hl.hidden = false; if (fn) fn(li); typeset(li); it.hints = hn; lab(); };
  const btn = (t, cls) => { const b = document.createElement("button"); b.type = "button"; b.className = "btn" + (cls ? " " + cls : ""); b.textContent = t; return b; };
  const row = document.createElement("div"); row.className = "row"; row.style.gap = "8px"; row.style.flexWrap = "wrap";
  if (it.cz) {
    head.innerHTML = `<div class="hint">🧩 Điền khuyết – kiến thức cần nhớ</div><div class="ktp-qt">${it.stem}</div><p class="hint">Gõ cụm từ còn thiếu vào ô (gõ không dấu cũng được). Chưa nhớ thì bấm “Gợi ý”.</p>`;
    box.appendChild(head); typeset(head);
    const w = it.ans.split(/\s+/), sk = w.map((x) => x.charAt(0) + x.slice(1).replace(/[^\s\-\/]/g, "_")).join("   ");
    hints = [["Gợi ý 1", `Gồm <b>${w.length}</b> từ, bắt đầu bằng chữ “<b>${esc(it.ans.charAt(0))}</b>”.`], ["Gợi ý 2", `<span class="ktp-skel">${esc(sk)}</span>`]];
    if (it.ds.length >= 2) { const o = [it.ans, ...it.ds.map((x) => ktPlain(x).trim())]; for (let i = o.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [o[i], o[j]] = [o[j], o[i]]; } hints.push(["Gợi ý 3", "Đáp án là một trong các cụm từ: " + o.map((x) => `<i>${esc(x)}</i>`).join(" · ")]); }
    const inp = document.createElement("input"); inp.type = "text"; inp.placeholder = "Cụm từ còn thiếu"; inp.style.flex = "1 1 220px"; inp.autocomplete = "off";
    const chk = btn("Kiểm tra", "primary"), giv = btn("Xem đáp án");
    const fin = (ok) => { inp.disabled = chk.disabled = true; giv.hidden = true; const sp = document.createElement("span"); sp.innerHTML = (ok ? "" : `Đáp án: <b>${esc(it.ans)}</b>. `) + "Câu đầy đủ: " + it.full; done(ok, sp); lab(); };
    const go = () => { if (it.done || !inp.value.trim()) return; fin(ktpSame(inp.value, it.ans)); };
    chk.onclick = go; inp.onkeydown = (e) => { if (e.key === "Enter") go(); }; giv.onclick = () => fin(false);
    lab(); row.append(inp, chk, hb, giv); box.append(row, hl, fb); setTimeout(() => inp.focus(), 50);
    return;
  }
  /* tự luận: ví dụ dễ của bài, gợi ý cách làm rồi từng bước */
  const steps = Array.isArray(it.a) ? it.a.filter((x) => !x.startsWith("#") && !/^Vậy\b/.test(x)) : [];
  head.innerHTML = `<div class="hint">✍️ Tự luận – ví dụ trong bài${it.dt ? ": " + it.dt : ""} <span class="chip lv-de">Mức độ: Dễ</span></div><div class="ktp-qt">${it.q}</div><p class="hint">Em tự làm ra giấy theo từng bước. Bí ở đâu thì bấm “Gợi ý” để được hướng dẫn bước tiếp theo.${it.num ? " Làm xong, điền đáp số vào ô rồi bấm “Kiểm tra”." : " Làm xong bấm “Xem lời giải” để đối chiếu."}</p>`;
  box.appendChild(head); typeset(head);
  if (it.m) hints.push(["Cách làm", it.m]); steps.forEach((x, k) => hints.push(["Bước " + (k + 1), ktpStepHint(x)]));
  if (!hints.length) hints.push(["Gợi ý", "Đọc lại phần “Kiến thức cần nhớ” của bài, tìm kiến thức liên quan đến câu hỏi."]);
  const sol = document.createElement("div"); sol.className = "ktp-sol"; sol.hidden = true; sol.innerHTML = `<b>Lời giải:</b> ` + ktSteps(it.a);
  const showSol = () => { sol.hidden = false; typeset(sol); };
  if (it.num) {
    const fill = document.createElement("div"); fill.className = "ktp-fill"; fill.innerHTML = `<b>Điền đáp số:</b> ${it.num.stem}`;
    const inp = document.createElement("input"); inp.type = "text"; inp.inputMode = "decimal"; inp.placeholder = "Đáp số"; inp.style.flex = "0 1 160px"; inp.autocomplete = "off";
    const chk = btn("Kiểm tra", "primary"), giv = btn("Xem lời giải");
    const fin = (ok) => { inp.disabled = chk.disabled = true; giv.hidden = true; showSol(); const sp = document.createElement("span"); sp.innerHTML = ok ? "Em làm rất tốt. Đối chiếu lời giải bên trên nhé." : `Đáp số đúng: <b>${esc(it.num.shown)}</b>. Đọc kĩ lời giải từng bước rồi tự làm lại nhé.`; done(ok, sp); lab(); };
    const go = () => { if (it.done || !inp.value.trim()) return; fin(ktpNumEq(inp.value, it.num.val)); };
    chk.onclick = go; inp.onkeydown = (e) => { if (e.key === "Enter") go(); }; giv.onclick = () => fin(false);
    lab(); row.append(inp, chk, hb, giv); box.append(hl, fill, row, sol, fb); typeset(fill);
    return;
  }
  const see = btn("👀 Xem lời giải"), yes = btn("✓ Em làm đúng", "primary"), no = btn("✗ Em làm chưa đúng");
  yes.hidden = no.hidden = true;
  see.onclick = () => { showSol(); see.hidden = hb.hidden = true; yes.hidden = no.hidden = false; };
  yes.onclick = () => { yes.disabled = no.disabled = true; done(true); };
  no.onclick = () => { yes.disabled = no.disabled = true; const sp = document.createElement("span"); sp.textContent = "Không sao! Đọc kĩ lời giải từng bước, rồi thử tự làm lại ví dụ này mà không nhìn lời giải nhé."; done(false, sp); };
  lab(); row.append(hb, see, yes, no); box.append(hl, row, sol, fb);
}
/* so đáp án điền khuyết: bỏ dấu, bỏ phần trong ngoặc, chấp nhận “a / b”, sai 1–2 kí tự với từ dài */
function ktpLev(a, b) { const d = Array.from({ length: b.length + 1 }, (_, i) => i); for (let i = 1; i <= a.length; i++) { let p = d[0]; d[0] = i; for (let j = 1; j <= b.length; j++) { const t = d[j]; d[j] = Math.min(d[j] + 1, d[j - 1] + 1, p + (a[i - 1] === b[j - 1] ? 0 : 1)); p = t; } } return d[b.length]; }
function ktpSame(inp, ans) {
  const n = (x) => ktNorm(String(x)).replace(/[^a-z0-9]+/g, " ").trim(), x = n(inp);
  const alts = new Set([ans, ans.replace(/\([^)]*\)/g, "")]); ans.split("/").forEach((a) => { alts.add(a); alts.add(a.replace(/\([^)]*\)/g, "")); });
  for (const a of alts) { const y = n(a); if (!y) continue; if (x === y) return true; const tol = (y.length >= 8 ? 1 : 0) + (y.length >= 16 ? 1 : 0); if (tol && ktpLev(x, y) <= tol) return true; }
  return false;
}
function ktpNumEq(inp, val) {
  const v = parseFloat(String(inp).trim().replace(/\s+/g, "").replace(/^\$|\$$/g, "").replace(",", ".").replace("−", "-"));
  if (!isFinite(v)) return false;
  return Math.abs(v - val) <= 1e-9 + (Number.isInteger(val) ? 0 : Math.abs(val) * 0.005);
}
function ktpFinish() {
  const R = KTP.run; if (!R) return;
  const total = R.items.length, r = ktpSave(R.u, R.c, R.right, total), ok = total && R.right / total >= KTP_OK;
  $("ktpProg").textContent = `Đúng ${R.right}/${total}`;
  $("ktpNext").hidden = true;
  $("ktpBody").innerHTML = `<div class="ktp-res ${ok ? "good" : "bad"}"><div class="ktp-big">${ok ? "🎉" : "📖"}</div><h3>${ok ? "Em đã nắm vững bài này!" : "Em cần ôn thêm bài này"}</h3><p>Đúng <b>${R.right}/${total}</b> câu.${ok ? (r.first && !isTeacher() && total >= 3 ? ` Lần đầu vững bài: +${KTP_TOK} token.` : "") : ` Cần đúng ít nhất ${Math.ceil(KTP_OK * total)} câu. Đọc lại phần “Kiến thức cần nhớ” và các ví dụ rồi luyện lại nhé.`}</p>${isTeacher() ? `<p class="hint">Thầy cô đang làm thử: kết quả không được lưu.</p>` : ""}<div class="row" style="gap:8px;justify-content:center"><button type="button" class="btn primary" id="ktpAgain">Luyện lại</button><button type="button" class="btn" id="ktpDone">Về bài học</button></div></div>`;
  $("ktpAgain").onclick = () => { const { u, c } = R; ktpStart(u, c); };
  $("ktpDone").onclick = ktpClose;
}
function ktpClose() { $("ktpModal").hidden = true; const R = KTP.run; KTP.run = null; if (R && !$("view-learn").hidden && LN.s === "kt") ktRender(); }
$("ktpNext").addEventListener("click", () => { const R = KTP.run; if (!R) return; if (R.i + 1 < R.items.length) { R.i++; ktpShow(); } else ktpFinish(); });
$("ktpClose").addEventListener("click", ktpClose);
if (window.__MOCK) window.__ktp = { items: ktpItems, mine: ktpMine, cz: ktpCloze, KTP, kts: () => KTS(), set: (s) => { curSubject = s; }, skAll: (a) => { SK.all = a; } };

